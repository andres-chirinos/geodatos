---
type: "Dataset"
title: "Localización de proyectos del Programa de Apoyo a la Producción Sectorial, 2013"
description: "El mapa presenta información sobre la distribución geográfica de proyectos que promueve el Fondo nacional de Desarrollo Alternativo (FONADAL) en los ámbitos de Desarrollo Integral, Desarrollo Económico, Social, Medio Ambiente e Institucional mediante el financiamiento de proyectos priorizados por a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/metadata.json"
    title: "Metadatos de geonode:fonadal_proyectos2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de proyectos del Programa de Apoyo a la Producción Sectorial, 2013"
    alt_label:
      - "geonode:fonadal_proyectos2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53546
      sha256: "c85f2b4186c704e4d852414dd287c9cd723287a30258542586b82a0f83c00f37"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 355645
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42293
      sha256: "a454a5e094db071de01c4d3b4696160df0f0d23b0f354e8ec6050180b74e3c23"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.121191, -18.123963, -63.885002, -15.392264]
---

# Localización de proyectos del Programa de Apoyo a la Producción Sectorial, 2013

El mapa presenta información sobre la distribución geográfica de proyectos que  promueve el Fondo nacional de Desarrollo Alternativo (FONADAL) en los ámbitos de Desarrollo Integral, Desarrollo Económico, Social, Medio Ambiente e Institucional mediante el financiamiento de proyectos priorizados  por actores locales. Elaborado por el FONADAL con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:fonadal_proyectos2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 535
- **Extensión WGS84:** `[-68.121191, -18.123963, -63.885002, -15.392264]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal_proyectos2013`).
[^metadata]: Metadatos de geonode:fonadal_proyectos2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal_proyectos2013/datapackage.json`).
