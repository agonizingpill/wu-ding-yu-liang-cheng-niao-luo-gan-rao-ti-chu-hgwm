        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "判别模型换版",
  "module": "模型换版",
  "caption": "模型换版",
  "detail": "错扣真雨和漏判鸟落的次数都没增加才准换。换版后旧判分失效，签认前得重算。",
  "path": "/model_changeovers",
  "columns": [
    {
      "name": "code",
      "label": "编号"
    },
    {
      "name": "gauge",
      "label": "秤架"
    },
    {
      "name": "candidate",
      "label": "候选模型"
    },
    {
      "name": "trial",
      "label": "试跑测评"
    },
    {
      "name": "from_model",
      "label": "旧版"
    },
    {
      "name": "to_model",
      "label": "新版"
    }
  ],
  "layout": "flip",
  "view": "stack",
  "actions": [
    {
      "name": "switch_model",
      "label": "执行换版",
      "path": "/model_changeovers/switch",
      "fields": [
        {
          "name": "code",
          "label": "换版编号",
          "kind": "text",
          "initial": "SWITCH-01"
        },
        {
          "name": "trial",
          "label": "试跑测评号",
          "kind": "text",
          "initial": "TRIAL-01"
        }
      ],
      "help": "标签更正先办成就拦住换版，需重测后再换。",
      "roles": [
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "model_changeovers";
        export async function render(root, role) {
          await workspace(root, role, page);

        }
