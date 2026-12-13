---
type: "Dataset"
title: "Producción de Zanahoria en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen principalmente en 3 áreas. La principal se ubica en la zona del Altiplano Central (centro), la segunda se ubica a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/metadata.json"
    title: "Metadatos de geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Zanahoria en el Departamento de La Paz"
    alt_label:
      - "geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1367655
      sha256: "8a0446c5cf078c04dd679c755704027ca4d9350ca44cfd9dfd58096088a246b9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3182106
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 188150
      sha256: "f3b068140a055fb967ad756ed2b85ad5594698c542c4f304830da15500145357"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Zanahoria en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen principalmente en 3 áreas. La principal se ubica en la zona del Altiplano Central (centro), la segunda se ubica al nor-oeste de la zona de los Valles Cerrados y una tercera se ubica hacia el sur-este de los Yungas del Norte. El municipio de Patacamaya es el principal, productor de zanahoria que de manera individual representa al 59% de la producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be`).
[^metadata]: Metadatos de geonode:zanahoria_40e44c64e7ab0012fc88719b29d777be en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zanahoria_40e44c64e7ab0012fc88719b29d777be/datapackage.json`).
