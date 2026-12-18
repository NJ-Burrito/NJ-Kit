import asyncio, base64, json, os, sys
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
# Screen control without restarting Claude Code (the "desk" MCP server does the same once loaded).
# uv run -q --with "mcp<2" python desk.py out.png Tool '{json}' [Tool '{json}' ...]   stops at the first error
KEY=open(os.path.expanduser("~/.claude/secrets/nj-employee-screen.key")).read().strip()
async def main():
    async with streamablehttp_client("http://127.0.0.1:8731/mcp",headers={"Authorization":"Bearer "+KEY}) as (r,w,_):
        async with ClientSession(r,w) as s:
            await s.initialize(); a=sys.argv[2:]
            for n,j in zip(a[::2],a[1::2]):
                c=await s.call_tool(n,json.loads(j)); print("##",n,"ERROR" if c.isError else "ok")
                if c.isError: print('STOPPED:',' '.join(i.text for i in c.content if i.type=='text')[:600]); return
                for i in c.content:
                    if i.type=="image": open(sys.argv[1],"wb").write(base64.b64decode(i.data))
                    elif i.type=="text":
                        t=i.text.replace("\\n","\n").replace('\\"','"'); print(t[:6000])
asyncio.run(main())

