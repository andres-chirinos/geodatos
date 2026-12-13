---
type: "Dataset"
title: "community_councils"
description: "Capa vectorial mapbiomas-colombia:community_councils de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/metadata.json"
    title: "Metadatos de mapbiomas-colombia:community_councils en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "community_councils"
    alt_label:
      - "mapbiomas-colombia:community_councils"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1658256
      sha256: "9200ba2a81d061e98b3aad543637237b059b7d5490cbcc94433485ebc9a24c6e"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8201615
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 418400
      sha256: "8d552cbc237333be9669765af1a263506f22e4be911448e837f9dbac97f4c100"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.0078, 0.3622, -72.7586, 11.1426]
---

# community_councils

Capa vectorial mapbiomas-colombia:community_councils de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:community_councils`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 210
- **Extensión WGS84:** `[-79.0078, 0.3622, -72.7586, 11.1426]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_community_councils`).
[^metadata]: Metadatos de mapbiomas-colombia:community_councils en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_community_councils/datapackage.json`).
