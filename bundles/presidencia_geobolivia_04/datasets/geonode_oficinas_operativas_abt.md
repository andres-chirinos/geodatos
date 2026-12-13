---
type: "Dataset"
title: "Localización de Oficinas Operativas de la ABT_ Bolivia 2017"
description: "El mapa muestra la localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/metadata.json"
    title: "Metadatos de geonode:oficinas_operativas_abt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Oficinas Operativas de la ABT_ Bolivia 2017"
    alt_label:
      - "geonode:oficinas_operativas_abt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6089
      sha256: "0a877a05c54124fae6981e2bd530db6d5a51307b4569158433cf300b81d7d3d9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15690
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26009
      sha256: "662a2e8852c6b56043f0d85a5fa042e32d331ceba4d776dee0d1f96c276bd56a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.962091, -22.170423, -57.792651, -10.821764]
---

# Localización de Oficinas Operativas de la ABT_ Bolivia 2017

El mapa muestra la localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT.

## Ficha técnica

- **Capa original:** `geonode:oficinas_operativas_abt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.962091, -22.170423, -57.792651, -10.821764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_operativas_abt`).
[^metadata]: Metadatos de geonode:oficinas_operativas_abt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_operativas_abt/datapackage.json`).
