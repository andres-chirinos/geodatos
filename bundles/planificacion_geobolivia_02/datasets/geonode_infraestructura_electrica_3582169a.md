---
type: "Dataset"
title: "Infraestructura eléctrica del área metropolitana de La Paz (2011)"
description: "Información geoespacial de la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica en la ciudad de La Paz. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/metadata.json"
    title: "Metadatos de geonode:infraestructura_electrica_3582169a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Infraestructura eléctrica del área metropolitana de La Paz (2011)"
    alt_label:
      - "geonode:infraestructura_electrica_3582169a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12538
      sha256: "121b5a37fd12e84e8ec070dcd29846d0c5728c1d796119d41976711aeff6083b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28735
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22083
      sha256: "ecd38f0894acdd3105dfebd687039d4ced7eca8ac49b4793a35cb22edff5ebde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039467, -16.637351, -68.061801, -15.765834]
---

# Infraestructura eléctrica del área metropolitana de La Paz (2011)

Información geoespacial de la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica en la ciudad de La Paz. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:infraestructura_electrica_3582169a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.039467, -16.637351, -68.061801, -15.765834]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infraestructura_electrica_3582169a`).
[^metadata]: Metadatos de geonode:infraestructura_electrica_3582169a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infraestructura_electrica_3582169a/datapackage.json`).
