---
type: "Dataset"
title: "OMVS_ENV_Cultur"
description: "Capa vectorial omvs:OMVS_ENV_Cultur de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_Cultur en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_Cultur"
    alt_label:
      - "omvs:OMVS_ENV_Cultur"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1248408
      sha256: "03bed19d2d27c2e2389d08c566e773b4875b8ca95c8c6eee110b6ff3344c548a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3558216
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 233873
      sha256: "622f072a831b9a6a0dffa9e245668556e0f212c55d0cd5bb2db2fad6f8fa84f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-15.266713, 15.559167, -13.121611, 16.750569]
---

# OMVS_ENV_Cultur

Capa vectorial omvs:OMVS_ENV_Cultur de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_Cultur`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1833
- **Extensión WGS84:** `[-15.266713, 15.559167, -13.121611, 16.750569]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_cultur`).
[^metadata]: Metadatos de omvs:OMVS_ENV_Cultur en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_cultur/datapackage.json`).
