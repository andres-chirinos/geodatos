---
type: "Dataset"
title: "Ingreso Per Cápita por Hogar 2011, Bolivia"
description: "Información geoespacial del ingreso promedio por cada individuo dentro de un hogar, expresado en monto de bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Inst…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/metadata.json"
    title: "Metadatos de geonode:ingreso_hogar_depto2011_d14ad8fb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ingreso Per Cápita por Hogar 2011, Bolivia"
    alt_label:
      - "geonode:ingreso_hogar_depto2011_d14ad8fb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450400
      sha256: "a13bfcb29c0ba5caa1c657c7ddefdd2c07f50251510c6768d7bdbc9dca7e3aad"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248605
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179156
      sha256: "2ac2799de4713e629e258b6d44b40a5a5226b9c15f7f755e1ae387576933c6a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Ingreso Per Cápita por Hogar 2011, Bolivia

Información geoespacial del ingreso promedio por cada individuo dentro de un hogar, expresado en monto de bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística, quien usó la Encuesta de Hogares del año 2011, a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:ingreso_hogar_depto2011_d14ad8fb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2011_d14ad8fb`).
[^metadata]: Metadatos de geonode:ingreso_hogar_depto2011_d14ad8fb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2011_d14ad8fb/datapackage.json`).
