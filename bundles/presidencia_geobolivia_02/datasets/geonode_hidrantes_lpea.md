---
type: "Dataset"
title: "Localización de hidrantes en las ciudades de La Paz y El Alto_ 2009"
description: "Este mapa representa la distribución geográfica de los hidrantes que consiste en una red de tuberías conectadas a un sistema de bombeo o suministro de agua, para la extinción de incendios, el cual, se encuentra instalado en el exterior de los distintos complejos urbanísticos de las ciudades de La P…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/metadata.json"
    title: "Metadatos de geonode:hidrantes_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de hidrantes en las ciudades de La Paz y El Alto_ 2009"
    alt_label:
      - "geonode:hidrantes_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10485
      sha256: "106553972a2b2602bb5bb26738fca7d9ba62a32bbbeac103b0e17212331ce098"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37764
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24490
      sha256: "21b27be83f47bc72275379158e87878683704f9cefb1e3ca2beb31d656c98b91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.221255, -16.567091, -68.051263, -16.453993]
---

# Localización de hidrantes en las ciudades de La Paz y El Alto_ 2009

Este mapa representa la distribución geográfica de los hidrantes que consiste en una red de tuberías conectadas a un sistema de bombeo o suministro de agua, para la extinción de incendios, el cual, se encuentra instalado en el exterior de los distintos complejos urbanísticos de las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:hidrantes_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 109
- **Extensión WGS84:** `[-68.221255, -16.567091, -68.051263, -16.453993]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrantes_lpea`).
[^metadata]: Metadatos de geonode:hidrantes_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrantes_lpea/datapackage.json`).
