---
type: "Dataset"
title: "Reserva Ecológica de Vida Silvestre Municipal Laguna Sucuará - GAM Roboré"
description: "Información geográfica de la Reserva Ecológica de Vida Silvestre Municipal Laguna Sucuará, creada mediante la Ley Municipal Nº 042/2017 de fecha 5 de octubre de 2017. Ubicada en la jurisdicción del Municipio de Roboré del departamento de Santa Cruz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/metadata.json"
    title: "Metadatos de geonode:mmayalagunasucuara_b37f8395 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Ecológica de Vida Silvestre Municipal Laguna Sucuará - GAM Roboré"
    alt_label:
      - "geonode:mmayalagunasucuara_b37f8395"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4120
      sha256: "f4f48e5161272bd63096df3503c88578c5d6fa3470570fd37f64ca7e67d0eb5a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2102
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17841
      sha256: "690cd380f4c438b68c6722c03d037c2c74b0157eb319e04034bb0d8ae84dc5a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-59.799435, -18.388491, -59.755003, -18.334738]
---

# Reserva Ecológica de Vida Silvestre Municipal Laguna Sucuará - GAM Roboré

Información geográfica de la Reserva Ecológica de Vida Silvestre Municipal Laguna Sucuará, creada mediante la Ley Municipal Nº 042/2017 de fecha 5 de octubre de 2017. Ubicada en la jurisdicción del Municipio de Roboré del departamento de Santa Cruz.

## Ficha técnica

- **Capa original:** `geonode:mmayalagunasucuara_b37f8395`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32721`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-59.799435, -18.388491, -59.755003, -18.334738]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayalagunasucuara_b37f8395`).
[^metadata]: Metadatos de geonode:mmayalagunasucuara_b37f8395 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayalagunasucuara_b37f8395/datapackage.json`).
