---
type: "Dataset"
title: "OAC_AD_Area urbana"
description: "Capa vectorial c_bo_oac:ROCHA_Area_UrbanaIntensivo de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_Area_UrbanaIntensivo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_AD_Area urbana"
    alt_label:
      - "c_bo_oac:ROCHA_Area_UrbanaIntensivo"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8367909
      sha256: "2b0317e800672cb7f555d6e6603f3b749dc9af3dcba6e855b8ee19cf90e49841"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23765943
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2795943
      sha256: "958d2cec48c3eb39c80c8f2519b0f6335ff0f9b052c7aecc2c4abca787012838"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.39028, -17.822384, -65.716052, -17.305559]
---

# OAC_AD_Area urbana

Capa vectorial c_bo_oac:ROCHA_Area_UrbanaIntensivo de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_Area_UrbanaIntensivo`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18995
- **Extensión WGS84:** `[-66.39028, -17.822384, -65.716052, -17.305559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_area_urbanaintensivo`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_Area_UrbanaIntensivo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_area_urbanaintensivo/datapackage.json`).
