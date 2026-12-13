---
type: "Dataset"
title: "recognized_peasant_community"
description: "Capa vectorial mapbiomas-peru:recognized_peasant_community de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/metadata.json"
    title: "Metadatos de mapbiomas-peru:recognized_peasant_community en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "recognized_peasant_community"
    alt_label:
      - "mapbiomas-peru:recognized_peasant_community"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 790997
      sha256: "1bbf900e1532d596c1499b39211e8ce3d525700bdac27df31c6fcd1778089ea9"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3535171
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 128169
      sha256: "8c723b02846c4f75708c3fa0d97aff09703d271bfebf804957a98625d17b370b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.0728, -17.2774, -69.1606, -2.2921]
---

# recognized_peasant_community

Capa vectorial mapbiomas-peru:recognized_peasant_community de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:recognized_peasant_community`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 297
- **Extensión WGS84:** `[-80.0728, -17.2774, -69.1606, -2.2921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_recognized_peasant_community`).
[^metadata]: Metadatos de mapbiomas-peru:recognized_peasant_community en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_recognized_peasant_community/datapackage.json`).
