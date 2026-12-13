---
type: "Dataset"
title: "quilombo"
description: "Capa vectorial mapbiomas-pampa:quilombo de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/metadata.json"
    title: "Metadatos de mapbiomas-pampa:quilombo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "quilombo"
    alt_label:
      - "mapbiomas-pampa:quilombo"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14717
      sha256: "93fb9cad36b1b24f0170fc2666c35982a7ae8c8595744a71d277ebd44187cbaa"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50537
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23010
      sha256: "88aa71dc2ed7215bea307fe21d2ec508e8077acd6897d28b62d499697cb13bf9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-53.7537, -30.961, -50.1213, -27.9662]
---

# quilombo

Capa vectorial mapbiomas-pampa:quilombo de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa:quilombo`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-53.7537, -30.961, -50.1213, -27.9662]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_quilombo`).
[^metadata]: Metadatos de mapbiomas-pampa:quilombo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_quilombo/datapackage.json`).
