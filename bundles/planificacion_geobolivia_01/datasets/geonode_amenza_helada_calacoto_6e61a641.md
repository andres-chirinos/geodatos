---
type: "Dataset"
title: "Amenza helada calacoto"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/metadata.json"
    title: "Metadatos de geonode:amenza_helada_calacoto_6e61a641 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenza helada calacoto"
    alt_label:
      - "geonode:amenza_helada_calacoto_6e61a641"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25803
      sha256: "1f8e7dbe0b839e413c33f30717ed2766e21c709a3db30525a91f649ab6b3b9af"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61043
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40529
      sha256: "9d5078ca1a71b4f4031d8d781e9fdcd449fabf94fc306dc9c3bafe16e60506bf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172522, -18.050041, -68.393402, -17.143467]
---

# Amenza helada calacoto

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenza_helada_calacoto_6e61a641`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.172522, -18.050041, -68.393402, -17.143467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_helada_calacoto_6e61a641`).
[^metadata]: Metadatos de geonode:amenza_helada_calacoto_6e61a641 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_helada_calacoto_6e61a641/datapackage.json`).
