---
type: "Dataset"
title: "Reservas de agua para la planta eléctrica HB (2010)"
description: "Información geoespacial de las reservas de agua destinadas al funcionamiento de las plantas HB (Hidroeléctrica Boliviana S. A.) en temporada de estiaje, fortaleciendo la oferta de energía eléctrica en el Sistema Interconectado Nacional (SIN). Elaborado por el Programa Andino de Formación y de Inves…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/metadata.json"
    title: "Metadatos de geonode:reservoirs_d7462ab3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reservas de agua para la planta eléctrica HB (2010)"
    alt_label:
      - "geonode:reservoirs_d7462ab3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2324
      sha256: "f020a20b225f6ab5104bf92d8da05b69bf861ab14406192d474f0cf56e9e9e64"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1575
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17362
      sha256: "fec2c74c46ad2810560c6c7c9956c8c82fb9b5ebb7cdccb3d9e404e90a2365b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.909431, -16.456273, -67.770641, -16.412541]
---

# Reservas de agua para la planta eléctrica HB (2010)

Información geoespacial de las reservas de agua destinadas al funcionamiento de las plantas HB (Hidroeléctrica Boliviana S. A.) en temporada de estiaje, fortaleciendo la oferta de energía eléctrica en el Sistema Interconectado Nacional (SIN). Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:reservoirs_d7462ab3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.909431, -16.456273, -67.770641, -16.412541]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservoirs_d7462ab3`).
[^metadata]: Metadatos de geonode:reservoirs_d7462ab3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservoirs_d7462ab3/datapackage.json`).
