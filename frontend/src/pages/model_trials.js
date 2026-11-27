        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "新旧模型同批盲测",
  "module": "试跑测评",
  "caption": "试跑测评",
  "detail": "新旧模型测同一批人工标注窗，比较错扣真雨与漏判鸟落次数。试跑分数不能拿去签认剔除。",
  "path": "/model_trials",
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
      "name": "revision",
      "label": "标签版次"
    },
    {
      "name": "false_deduct_old",
      "label": "旧版错扣真雨"
    },
    {
      "name": "false_deduct_new",
      "label": "新版错扣真雨"
    },
    {
      "name": "miss_old",
      "label": "旧版漏判鸟落"
    },
    {
      "name": "miss_new",
      "label": "新版漏判鸟落"
    },
    {
      "name": "token",
      "label": "试跑任务"
    }
  ],
  "layout": "stack",
  "view": "table",
  "actions": [
    {
      "name": "evaluate_trial",
      "label": "发起同批盲测",
      "path": "/model_trials/evaluate",
      "fields": [
        {
          "name": "candidate",
          "label": "候选编号",
          "kind": "text",
          "initial": "CAND-01"
        }
      ],
      "help": "新旧模型测同一批盲测窗，盲测窗不进训练。",
      "roles": [
        "operator",
        "reviewer"
      ],
      "success": "已写入"
    },
    {
      "name": "record_trial",
      "label": "登记试跑结果",
      "path": "/model_trials/record",
      "fields": [
        {
          "name": "code",
          "label": "测评编号",
          "kind": "text",
          "initial": "TRIAL-01"
        },
        {
          "name": "token",
          "label": "试跑任务",
          "kind": "token",
          "initial": ""
        }
      ],
      "help": "登记盲测对比结果，作为换版依据。",
      "roles": [
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "model_trials";
        export async function render(root, role) {
          await workspace(root, role, page);

        }
