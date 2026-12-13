---
type: "Dataset"
title: "quilombola_territories"
description: "Capa vectorial mapbiomas-pampa-col3:quilombola_territories de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/metadata.json"
    title: "Metadatos de mapbiomas-pampa-col3:quilombola_territories en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "quilombola_territories"
    alt_label:
      - "mapbiomas-pampa-col3:quilombola_territories"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14761
      sha256: "9cac1a6b09ae36c300182424063bca8216869d23bfec4ee568758f598535b8b4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50229
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22964
      sha256: "28c59c9da1bf419d79bb95ac2aa06fa54aa62b420044a7d2b264a6427af9c3ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-53.7537, -30.961, -50.1213, -27.9709]
---

# quilombola_territories

Capa vectorial mapbiomas-pampa-col3:quilombola_territories de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa-col3:quilombola_territories`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-53.7537, -30.961, -50.1213, -27.9709]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_quilombola_territories`).
[^metadata]: Metadatos de mapbiomas-pampa-col3:quilombola_territories en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_quilombola_territories/datapackage.json`).
