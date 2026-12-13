---
type: "Dataset"
title: "Tasa de termino a 8vo de primaria (en %) Bolivia (2001)"
description: "Presenta la tasa de género de termino a 8º de primaria, identificada por municipio. Identificando el porcentaje de niños por municipio que para el 2001 culminaron de cursar el 8vo de primaria. Este indicador, representa la vulnerabilidad por factores inherentes al sistema educativo: condiciones de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/metadata.json"
    title: "Metadatos de geonode:tasadeterminoa8odeprimariaen2001_902b0d64 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de termino a 8vo de primaria (en %) Bolivia (2001)"
    alt_label:
      - "geonode:tasadeterminoa8odeprimariaen2001_902b0d64"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586748
      sha256: "f95cefdf96f2c47e5b1a6f46bc0e073c71b5d3fd3c54e792f7fd9d7446e52d6f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24558289
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de termino a 8vo de primaria (en %) Bolivia (2001)

Presenta la tasa de género de termino a 8º de primaria, identificada por municipio. Identificando el porcentaje de niños por municipio que para el 2001 culminaron de cursar el 8vo de primaria. Este indicador, representa la vulnerabilidad por factores inherentes al sistema educativo: condiciones de oferta educativa, maestros, infraestructura, materiales, contexto socioeconómico de las regiones y disponibilidad de ingresos de los hogares. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006.

## Ficha técnica

- **Capa original:** `geonode:tasadeterminoa8odeprimariaen2001_902b0d64`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasadeterminoa8odeprimariaen2001_902b0d64`).
[^metadata]: Metadatos de geonode:tasadeterminoa8odeprimariaen2001_902b0d64 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasadeterminoa8odeprimariaen2001_902b0d64/datapackage.json`).
