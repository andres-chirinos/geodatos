---
type: "Dataset"
title: "OAC_RISK_ROCHA_Inundacion Infra Pontual"
description: "Capa vectorial c_bo_oac:ROCHA_RInundacionInfraPntual de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_RInundacionInfraPntual en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_RISK_ROCHA_Inundacion Infra Pontual"
    alt_label:
      - "c_bo_oac:ROCHA_RInundacionInfraPntual"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17611
      sha256: "554bfbd7044df46e9043c1ef9857b20ad7f0178e605ca0dfbafc123be5e379c3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 111415
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27623
      sha256: "30e04885e0669b949deacfeea4140fb5f45bb36328d1461063772120a24369bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.341696, -17.594881, -65.835227, -17.374997]
---

# OAC_RISK_ROCHA_Inundacion Infra Pontual

Capa vectorial c_bo_oac:ROCHA_RInundacionInfraPntual de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_RInundacionInfraPntual`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-66.341696, -17.594881, -65.835227, -17.374997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfrapntual`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_RInundacionInfraPntual en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfrapntual/datapackage.json`).
