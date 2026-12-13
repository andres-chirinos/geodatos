---
type: "Dataset"
title: "Localización de proyectos del Programa de Apoyo a la Producción Sectorial (2013)"
description: "Información sobre la distribución geográfica de proyectos que promueve el Fondo nacional de Desarrollo Alternativo (FONADAL) en los ámbitos de Desarrollo Integral, Desarrollo Económico, Social, Medio Ambiente e Institucional mediante el financiamiento de proyectos priorizados por actores locales. E…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/metadata.json"
    title: "Metadatos de geonode:fonadal_proyectos2013_fa5d308b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de proyectos del Programa de Apoyo a la Producción Sectorial (2013)"
    alt_label:
      - "geonode:fonadal_proyectos2013_fa5d308b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49837
      sha256: "4aa701c6d3eb122d5e57d3dc1af762a410aaeed00e00d16f6a290ed42cc37fda"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 363027
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42290
      sha256: "ff278e64d919dfa67fbdcbe5891300e7690be58e04636825dbed9961d5b8fe1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.121191, -18.123963, -63.885002, -15.392264]
---

# Localización de proyectos del Programa de Apoyo a la Producción Sectorial (2013)

Información sobre la distribución geográfica de proyectos que promueve el Fondo nacional de Desarrollo Alternativo (FONADAL) en los ámbitos de Desarrollo Integral, Desarrollo Económico, Social, Medio Ambiente e Institucional mediante el financiamiento de proyectos priorizados por actores locales. Elaborado por el FONADAL con datos actualizados a mayo de 2013. En la actualidad conocido como FONADIN, es una entidad que opera bajo el Ministerio de Desarrollo Rural y Tierras.

## Ficha técnica

- **Capa original:** `geonode:fonadal_proyectos2013_fa5d308b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 535
- **Extensión WGS84:** `[-68.121191, -18.123963, -63.885002, -15.392264]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal_proyectos2013_fa5d308b`).
[^metadata]: Metadatos de geonode:fonadal_proyectos2013_fa5d308b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal_proyectos2013_fa5d308b/datapackage.json`).
