import { createSlice } from "@reduxjs/toolkit";

const interactionSlice = createSlice({
  name: "interactions",

  initialState: {
    interactions: [],
  },

  reducers: {
    setInteractions: (state, action) => {
      state.interactions = action.payload;
    },

    addInteraction: (state, action) => {
      state.interactions.push(action.payload);
    },
  },
});

export const { setInteractions, addInteraction } = interactionSlice.actions;

export default interactionSlice.reducer;