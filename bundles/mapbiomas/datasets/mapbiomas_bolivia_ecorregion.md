---
type: "Dataset"
title: "ecorregion"
description: "Capa vectorial mapbiomas-bolivia:ecorregion de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:ecorregion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecorregion"
    alt_label:
      - "mapbiomas-bolivia:ecorregion"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6938809
      sha256: "450f862f877bfb820bf257ef26301841b5d21b44b85428e1ce7514edeca40282"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41503713
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3073641
      sha256: "ac0feacb1221f67ce648c7bdbbefbe4748e2cc38d2ecb141b6ac37adcfe7819e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6444, -22.898, -57.4534, -9.6648]
---

# ecorregion

Capa vectorial mapbiomas-bolivia:ecorregion de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:ecorregion`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.6444, -22.898, -57.4534, -9.6648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_ecorregion`).
[^metadata]: Metadatos de mapbiomas-bolivia:ecorregion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_ecorregion/datapackage.json`).
