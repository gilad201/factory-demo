# splitbill

Split a restaurant bill between friends, with tip. A tiny demo repo for
[code-factory](https://github.com/gilad201/code-factory): it has a real bug and a missing feature to
hand the factory.

```sh
uv run splitbill 100 3 --tip 15
```

## Try the factory on it

```sh
cfl add "fix: splitbill's shares don't add up to the total when it doesn't divide evenly (100.00 between 3 loses a cent)"
cfl add "add a --json flag to the splitbill CLI that prints the shares as a JSON list of amounts"
```
