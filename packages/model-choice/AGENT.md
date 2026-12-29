# sunholo/model_choice

## Modules

- `sunholo/model_choice/list` (pure): `entry`, `listed`, `pick`, `level`, `rows`, `shown`, `keyName`, `keyCommand`; types `Choice`, `Listed`.
- `sunholo/model_choice/store` (`FS`, `Env`): `named`, `available`, `usual`, `remember`, `lacking`, `refusal`, `text`; type `Harness`.
- `sunholo/model_choice/key` (`FS`, `Env`, `Process`): `keyFor`.

## Use

```ailang
import pkg/sunholo/model_choice/list (entry, keyName, pick)
import pkg/sunholo/model_choice/store (Harness, named, usual)
import pkg/sunholo/model_choice/key (keyFor)

let h: Harness = { dir: "${home}/.my-agent", builtIn: [entry("haiku", "claude-haiku-5-5")], keyOf: keyName }
let choice = if said == "" then usual(h) else pick(said, named(h))    -- Ok({ model, effort })
let key = keyFor(h, model)                                            -- Ok("sk-..."), or Err(why)
```

## The file: `models` in `dir`

- `model NAME MODEL [EFFORT]`: a name of the person's own. It comes before your built-in list, and replaces a built-in name.
- `key VARIABLE COMMAND`: a shell command that prints the key. Any other line is passed over.

`usual` gives the last choice passed to `remember`, or else the first model on the list that has a key.

## Rules

- **`keyFor` runs a command from the person's file**, each time it is called and the variable is not set. Call it once and keep the
  key. Don't let a model write that file.
- **The key is a plain string.** Don't print it, save it, or put it in a command line. Commands your agent runs don't see a key that
  was fetched this way, but they do see one that came from the environment.
- **Listing never fetches a key.** `available` counts a model as ready if there is a command for its key.
- **Other providers:** pass your own function as `keyOf`. `keyName` knows OpenAI (`gpt-`), Anthropic (`claude-`), Gemini (`gemini-`) and OpenRouter (`openrouter:`).
- `pick` takes any text with a `-` or `:` as a model's full name, and doesn't check that it exists.
