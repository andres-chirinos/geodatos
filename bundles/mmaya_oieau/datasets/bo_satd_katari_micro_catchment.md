---
type: "Dataset"
title: "micro_catchment"
description: "Capa vectorial bo_satd_katari:micro_catchment de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/metadata.json"
    title: "Metadatos de bo_satd_katari:micro_catchment en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "micro_catchment"
    alt_label:
      - "bo_satd_katari:micro_catchment"
      - "geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 558603
      sha256: "77b7578ae8bc3ada077e29de137242efbb308fe48fdbcafc0d3eafcc43cce230"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1742236
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215860
      sha256: "3b57007eca8240666fea1791c24fd33ee1bdb08dcfe92feba7f5c5b1da7e0279"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231518, -17.059174, -68.063712, -15.954543]
---

# micro_catchment

Capa vectorial bo_satd_katari:micro_catchment de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bo_satd_katari:micro_catchment`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment`](https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-69.231518, -17.059174, -68.063712, -15.954543]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_bo_satd_katari_micro_catchment`).
[^metadata]: Metadatos de bo_satd_katari:micro_catchment en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/bo_satd_katari_micro_catchment/datapackage.json`).
