---
type: "Dataset"
title: "KE_SW_Basins"
description: "Capa vectorial c_ke:hybas_lake_af_lev07_v1c de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/metadata.json"
    title: "Metadatos de c_ke:hybas_lake_af_lev07_v1c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_Basins"
    alt_label:
      - "c_ke:hybas_lake_af_lev07_v1c"
      - "geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21190316
      sha256: "f332e792d6c0e44b45f374a0b955172b7f25bd960fef4a5e7c9b847d3910c3de"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 108346207
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 13650124
      sha256: "4202106ffae98f9768ab853e735a3c1507c891d7e17b593ab037498a30e6d311"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-18.163118, -34.837031, 54.538118, 37.563143]
---

# KE_SW_Basins

Capa vectorial c_ke:hybas_lake_af_lev07_v1c de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:hybas_lake_af_lev07_v1c`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c)[^archive]
- **Fecha de archivado:** `2026-05-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12350
- **Extensión WGS84:** `[-18.163118, -34.837031, 54.538118, 37.563143]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hybas_lake_af_lev07_v1c`).
[^metadata]: Metadatos de c_ke:hybas_lake_af_lev07_v1c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hybas_lake_af_lev07_v1c/datapackage.json`).
