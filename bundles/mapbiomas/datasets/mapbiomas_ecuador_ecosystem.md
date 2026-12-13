---
type: "Dataset"
title: "ecosystem"
description: "Capa vectorial mapbiomas-ecuador:ecosystem de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:ecosystem en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecosystem"
    alt_label:
      - "mapbiomas-ecuador:ecosystem"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28725516
      sha256: "1800563c5b1bb8a21ba351c14344cc2df4c5cd3dde91313c25da4d425ebdf523"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 186985660
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28135689
      sha256: "de01da7bd848834251705ad1e41e7f13942ccaed4c7ae0eca849cc5dc92b2163"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.0835, -5.0133, -75.1983, 1.4546]
---

# ecosystem

Capa vectorial mapbiomas-ecuador:ecosystem de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:ecosystem`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-81.0835, -5.0133, -75.1983, 1.4546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ecosystem`).
[^metadata]: Metadatos de mapbiomas-ecuador:ecosystem en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ecosystem/datapackage.json`).
