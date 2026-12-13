---
type: "Dataset"
title: "Mapa de centrales termoelectricas de Bolivia_ 2002"
description: "Este mapa muestra la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica de las centrales termoeléctricas de Bolivia, lineas de alta y media tensión además de las estaciones de transformación. Elaborado por la Unidad de Ordenamiento Territorial del Minist…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/metadata.json"
    title: "Metadatos de geonode:centraltermoelectrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de centrales termoelectricas de Bolivia_ 2002"
    alt_label:
      - "geonode:centraltermoelectrica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5355
      sha256: "173f06b9a0e9e3afffccd0846462336b72c553d71ddc2bc9bb41232a936575a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15858
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22308
      sha256: "4c018231fd094abe02927026ca59a936ded7c470d67ed8d9eef50bdbdd071820"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.820553, -22.677076, -57.816493, -10.88512]
---

# Mapa de centrales termoelectricas de Bolivia_ 2002

Este mapa muestra la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica de las centrales termoeléctricas de Bolivia, lineas de alta y media tensión además de las estaciones de transformación. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:centraltermoelectrica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-68.820553, -22.677076, -57.816493, -10.88512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centraltermoelectrica`).
[^metadata]: Metadatos de geonode:centraltermoelectrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centraltermoelectrica/datapackage.json`).
