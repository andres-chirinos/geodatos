---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Mancha Urbana"
description: "Información geoespacial del polígono de centros poblados de áreas amanzanadas, con datos del Censo Nacional de Población y Vivienda 2012. Descripción por campo: • Shape: tipo poligono • nom ciu: Nombre de las ciudades. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua e…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_e9931a98 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Mancha Urbana"
    alt_label:
      - "geonode:mancha_urbana_e9931a98"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30923
      sha256: "f7ad1287b09bd3faeba1475b777c6a251837c683e89bc679086d311c6345c2f1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101295
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35840
      sha256: "30a854945402cbb0276831b1926519bddbe0c4b270d6428ee4b38c0d79af6db9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.733797, -67.949688, -16.397085]
---

# PDC Cuenca Alta del río La Paz - Mancha Urbana

Información geoespacial del polígono de centros poblados de áreas amanzanadas, con datos del Censo Nacional de Población y Vivienda 2012. Descripción por campo: • Shape: tipo poligono • nom ciu: Nombre de las ciudades. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_e9931a98`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.186667, -16.733797, -67.949688, -16.397085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_e9931a98`).
[^metadata]: Metadatos de geonode:mancha_urbana_e9931a98 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_e9931a98/datapackage.json`).
