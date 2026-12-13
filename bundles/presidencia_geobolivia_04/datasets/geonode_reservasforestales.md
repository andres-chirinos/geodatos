---
type: "Dataset"
title: "Mapa de Reservas Forestales de Bolivia_ 2002"
description: "Este mapa representa la distribución geográfica y los limites de las reservas forestales en Bolivia que presentan una figura jurídica proponiendo la protección de las áreas naturales de bosque nativo por su importancia en la producción de oxigeno, absorción de CO2, fijación del hidrógeno a la tierr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/metadata.json"
    title: "Metadatos de geonode:reservasforestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Reservas Forestales de Bolivia_ 2002"
    alt_label:
      - "geonode:reservasforestales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 239480
      sha256: "ab31db9313f558372945af376be2949e437e0a85fb0808def9ea768df7b40bfc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 474100
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58691
      sha256: "613b63e69075311708be3d951330e9ba0acba1e1f67b357a8773e906d1cd0a42"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.068167, -22.630181, -60.639638, -11.856728]
---

# Mapa de Reservas Forestales de Bolivia_ 2002

Este mapa representa la distribución geográfica y los limites de las reservas forestales en Bolivia que presentan una figura jurídica proponiendo la protección de las áreas naturales de bosque nativo por su importancia en la producción de oxigeno, absorción de CO2, fijación del hidrógeno a la tierra y por ende producción de agua. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:reservasforestales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-69.068167, -22.630181, -60.639638, -11.856728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservasforestales`).
[^metadata]: Metadatos de geonode:reservasforestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservasforestales/datapackage.json`).
