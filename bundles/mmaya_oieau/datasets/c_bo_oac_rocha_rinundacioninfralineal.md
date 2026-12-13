---
type: "Dataset"
title: "OAC_RISK_ROCHA_Inundacion Infra Lineal"
description: "Capa vectorial c_bo_oac:ROCHA_RInundacionInfraLineal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/metadata.json"
    title: "Metadatos de c_bo_oac:ROCHA_RInundacionInfraLineal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_RISK_ROCHA_Inundacion Infra Lineal"
    alt_label:
      - "c_bo_oac:ROCHA_RInundacionInfraLineal"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1377519
      sha256: "274b60d178c5ea612aba302fedd01221ab957009279d94874fce4a265f6dc0b8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15487712
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 143029
      sha256: "966738ee2ba2bce964617bf7f74e0d57cc2d3a00eb5785640b874aa6e45e3652"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.34249, -17.63149, -65.788864, -17.374491]
---

# OAC_RISK_ROCHA_Inundacion Infra Lineal

Capa vectorial c_bo_oac:ROCHA_RInundacionInfraLineal de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:ROCHA_RInundacionInfraLineal`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7471
- **Extensión WGS84:** `[-66.34249, -17.63149, -65.788864, -17.374491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_rinundacioninfralineal`).
[^metadata]: Metadatos de c_bo_oac:ROCHA_RInundacionInfraLineal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_rinundacioninfralineal/datapackage.json`).
