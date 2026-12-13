---
type: "Dataset"
title: "Producción de Papaliza en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica entre…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papaliza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papaliza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/metadata.json"
    title: "Metadatos de geonode:papaliza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Papaliza en el Departamento de La Paz"
    alt_label:
      - "geonode:papaliza"
      - "geodatosbolivia_presidencia_geobolivia_geonode_papaliza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papaliza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1033847
      sha256: "7e07c338247e74e5b18e300e24e8561b0c31afbeaba986f74638d8f1c0efceef"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papaliza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2436313
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papaliza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 201462
      sha256: "fd09e33737c8438dfbfce832e68e1982d800e61ea1ad3e89ffebd2eafea47fd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -14.497991]
---

# Producción de Papaliza en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica entre el Altiplano Norte (sur-este) y el Altiplano Central (municipios del nor-este) y la segunda área se ubica al nor-oeste de la zona de los Valles Cerrados. La tercera área se ubica al sur-este de la zona de los Valles Cerrados y el Altiplano Central. La producción de papalisa tiene una buena cobertura municipal ya que se produce en 63 de los 87 municipios del departamento. El municipio que sobresale como mayor productor de papalisa es Sorata que tiene el 52% de la producción total del departamento.

## Ficha técnica

- **Capa original:** `geonode:papaliza`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_papaliza`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papaliza)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papaliza) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papaliza`).
[^metadata]: Metadatos de geonode:papaliza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papaliza/datapackage.json`).
