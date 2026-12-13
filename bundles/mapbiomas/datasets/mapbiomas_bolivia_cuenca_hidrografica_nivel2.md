---
type: "Dataset"
title: "cuenca-hidrografica-nivel2"
description: "Capa vectorial mapbiomas-bolivia:cuenca-hidrografica-nivel2 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:cuenca-hidrografica-nivel2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cuenca-hidrografica-nivel2"
    alt_label:
      - "mapbiomas-bolivia:cuenca-hidrografica-nivel2"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3324471
      sha256: "ef85ec3e3eae683249ed7cae1aeebfccd3cd1b16164f864d6239a86108980ab2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15586804
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 643052
      sha256: "651f643a69d51255a8e3aa333523acf784402e91ebd528970637049450076140"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6444, -22.898, -57.4534, -9.6648]
---

# cuenca-hidrografica-nivel2

Capa vectorial mapbiomas-bolivia:cuenca-hidrografica-nivel2 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:cuenca-hidrografica-nivel2`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.6444, -22.898, -57.4534, -9.6648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel2`).
[^metadata]: Metadatos de mapbiomas-bolivia:cuenca-hidrografica-nivel2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel2/datapackage.json`).
