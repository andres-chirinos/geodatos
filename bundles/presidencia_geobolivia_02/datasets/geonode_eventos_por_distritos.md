---
type: "Dataset"
title: "Número de eventos por distritos en las ciudades de La Paz y El Alto"
description: "Este mapa representa el número de eventos en los distritos de la ciudad de El Alto y macrodistritos de la ciudad de La Paz, Conteniendo la información únicamente del número de eventos ocurridos desde el año 1970 hasta el 2007. Elaborado por el Programa Andino de Formación y de Investigación sobre l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/metadata.json"
    title: "Metadatos de geonode:eventos_por_distritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Número de eventos por distritos en las ciudades de La Paz y El Alto"
    alt_label:
      - "geonode:eventos_por_distritos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22248
      sha256: "d439fe0ce8002efc6b85c2a0975b1f3ec8f282dffc84551be66106bf1608a47d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52958
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47406
      sha256: "972937f192cacc8a298b8d49a498761f4a11b94b37a5802c798d8f8fdc99ac08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.304961, -16.634489, -67.623439, -15.766181]
---

# Número de eventos por distritos en las ciudades de La Paz y El Alto

Este mapa representa el número de eventos en los distritos de la ciudad de El Alto y macrodistritos de la ciudad de La Paz, Conteniendo la información únicamente del número de eventos ocurridos desde el año 1970 hasta el 2007. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:eventos_por_distritos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.304961, -16.634489, -67.623439, -15.766181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eventos_por_distritos`).
[^metadata]: Metadatos de geonode:eventos_por_distritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eventos_por_distritos/datapackage.json`).
