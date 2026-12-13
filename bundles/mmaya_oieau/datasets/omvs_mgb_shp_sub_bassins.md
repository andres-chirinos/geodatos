---
type: "Dataset"
title: "OMVS_SW_MGB_sous_bassins"
description: "Capa vectorial omvs:MGB_shp_sub_bassins de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/metadata.json"
    title: "Metadatos de omvs:MGB_shp_sub_bassins en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_MGB_sous_bassins"
    alt_label:
      - "omvs:MGB_shp_sub_bassins"
      - "geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3200220
      sha256: "fabdf0248ecee4d1942f6b780e7c23040851b75b50f75cd22a22c9d8b6c6c191"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41399516
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22392986
      sha256: "9caa0724b7a4f0a5e57270303e6c813e3d7d696df46e79228209907a5faaf29e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.567083, 10.356244, -6.162913, 18.47708]
---

# OMVS_SW_MGB_sous_bassins

Capa vectorial omvs:MGB_shp_sub_bassins de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:MGB_shp_sub_bassins`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-16.567083, 10.356244, -6.162913, 18.47708]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_mgb_shp_sub_bassins`).
[^metadata]: Metadatos de omvs:MGB_shp_sub_bassins en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_mgb_shp_sub_bassins/datapackage.json`).
