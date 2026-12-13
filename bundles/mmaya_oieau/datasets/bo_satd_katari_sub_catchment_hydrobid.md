---
type: "Dataset"
title: "sub_catchment_hydrobid"
description: "Capa vectorial bo_satd_katari:sub_catchment_hydrobid de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/metadata.json"
    title: "Metadatos de bo_satd_katari:sub_catchment_hydrobid en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sub_catchment_hydrobid"
    alt_label:
      - "bo_satd_katari:sub_catchment_hydrobid"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 72793
      sha256: "c3e3efc66f9724cffd1e873f3ab7b2693262b309fbcb7cbe1d0c7f1140d88d39"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 370368
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87593
      sha256: "492eeb9eb23d5c1e9a8155d50b5dc31b5310a0b46f786bff738345dce423723c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.7125, -17.254167, -67.808333, -15.783333]
---

# sub_catchment_hydrobid

Capa vectorial bo_satd_katari:sub_catchment_hydrobid de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:sub_catchment_hydrobid`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-69.7125, -17.254167, -67.808333, -15.783333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_sub_catchment_hydrobid`).
[^metadata]: Metadatos de bo_satd_katari:sub_catchment_hydrobid en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_sub_catchment_hydrobid/datapackage.json`).
