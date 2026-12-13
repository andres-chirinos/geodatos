---
type: "Dataset"
title: "department"
description: "Capa vectorial mapbiomas-uruguay:department de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_department)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/metadata.json"
    title: "Metadatos de mapbiomas-uruguay:department en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "department"
    alt_label:
      - "mapbiomas-uruguay:department"
      - "geodatosbolivia_mapbiomas_mapbiomas_uruguay_department"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 686165
      sha256: "b153bbe4c841f85ab6507291c7ee8b393738e0d869d7da394390c4c5ccb7de88"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3028304
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 230495
      sha256: "c186b54d705dcb2ab3857defd899909b96b886bfd77fc3ee4bd07bd332e2d835"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-58.4388, -34.9739, -53.1811, -30.0856]
---

# department

Capa vectorial mapbiomas-uruguay:department de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-uruguay:department`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_uruguay_department`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-58.4388, -34.9739, -53.1811, -30.0856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_department) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_department`).
[^metadata]: Metadatos de mapbiomas-uruguay:department en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_department/datapackage.json`).
