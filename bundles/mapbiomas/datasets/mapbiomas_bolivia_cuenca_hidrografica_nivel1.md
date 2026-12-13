---
type: "Dataset"
title: "cuenca-hidrografica-nivel1"
description: "Capa vectorial mapbiomas-bolivia:cuenca-hidrografica-nivel1 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:cuenca-hidrografica-nivel1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cuenca-hidrografica-nivel1"
    alt_label:
      - "mapbiomas-bolivia:cuenca-hidrografica-nivel1"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1091784
      sha256: "6d7b227f754f06d9f53e71d4e34260e74d707e6ac605062db0766212427ca0f6"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5291193
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 268015
      sha256: "a0695e7391e57f788aae36a9a4e350f7af1b8cfeadafb52a1dade0b0dce45e5d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6444, -22.898, -57.4534, -9.6648]
---

# cuenca-hidrografica-nivel1

Capa vectorial mapbiomas-bolivia:cuenca-hidrografica-nivel1 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:cuenca-hidrografica-nivel1`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.6444, -22.898, -57.4534, -9.6648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_cuenca_hidrografica_nivel1`).
[^metadata]: Metadatos de mapbiomas-bolivia:cuenca-hidrografica-nivel1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_cuenca_hidrografica_nivel1/datapackage.json`).
