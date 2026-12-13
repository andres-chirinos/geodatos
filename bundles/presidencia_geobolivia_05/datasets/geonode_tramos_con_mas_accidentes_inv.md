---
type: "Dataset"
title: "tramos_con_mas_accidentes_inv"
description: "Capa vectorial geonode:tramos_con_mas_accidentes_inv de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/metadata.json"
    title: "Metadatos de geonode:tramos_con_mas_accidentes_inv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tramos_con_mas_accidentes_inv"
    alt_label:
      - "geonode:tramos_con_mas_accidentes_inv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1256175
      sha256: "8b3d00dfbb366d910edf91550365cc5e08da7e55f8b9b8fab7feba1d9997a92c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2575222
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.128946, -22.730705, -62.500795, -11.026653]
---

# tramos_con_mas_accidentes_inv

Capa vectorial geonode:tramos_con_mas_accidentes_inv de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:tramos_con_mas_accidentes_inv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-69.128946, -22.730705, -62.500795, -11.026653]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tramos_con_mas_accidentes_inv`).
[^metadata]: Metadatos de geonode:tramos_con_mas_accidentes_inv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tramos_con_mas_accidentes_inv/datapackage.json`).
