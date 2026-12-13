---
type: "Dataset"
title: "expansion_or_titling_application"
description: "Capa vectorial mapbiomas-peru:expansion_or_titling_application de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/metadata.json"
    title: "Metadatos de mapbiomas-peru:expansion_or_titling_application en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "expansion_or_titling_application"
    alt_label:
      - "mapbiomas-peru:expansion_or_titling_application"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 461461
      sha256: "f614dd918948965c5f022c601c283b86d5956ec22fd81160cf936c6d173d5965"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2349117
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109243
      sha256: "f0505b32f9591039c738540c57dc7afd6f825f0c448136e08eaee9284059901b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.6518, -12.8631, -69.3126, -2.0885]
---

# expansion_or_titling_application

Capa vectorial mapbiomas-peru:expansion_or_titling_application de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:expansion_or_titling_application`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 258
- **Extensión WGS84:** `[-78.6518, -12.8631, -69.3126, -2.0885]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_expansion_or_titling_application`).
[^metadata]: Metadatos de mapbiomas-peru:expansion_or_titling_application en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_expansion_or_titling_application/datapackage.json`).
