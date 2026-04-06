import re
patt=re.compile(r"<script>|['\"] *or *1=1", flags=re.IGNORECASE | re.UNICODE)
def detector(analysis):
    if patt.search(analysis.get('url','')) or patt.search(analysis.get('body','')):
        return True
    else:
        return False

