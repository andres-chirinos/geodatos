---
type: "Dataset"
title: "marine_reserve"
description: "Capa vectorial mapbiomas-ecuador:marine_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:marine_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "marine_reserve"
    alt_label:
      - "mapbiomas-ecuador:marine_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 591493
      sha256: "e1f3861ff4df22d946725ca85f7936ed1d3a485f096664760614eb1b3d968eec"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3746898
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108580
      sha256: "c67a3c9878fae44a03c0d129e4f3c73e755399b46dcc6a2008b16a9cc482b5bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-93.0076, -3.2615, -79.986, 3.3958]
---

# marine_reserve

Capa vectorial mapbiomas-ecuador:marine_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:marine_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-93.0076, -3.2615, -79.986, 3.3958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_marine_reserve`).
[^metadata]: Metadatos de mapbiomas-ecuador:marine_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_marine_reserve/datapackage.json`).
