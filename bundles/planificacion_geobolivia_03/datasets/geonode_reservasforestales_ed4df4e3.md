---
type: "Dataset"
title: "Reservas Forestales de Bolivia (2002)"
description: "Información geoespacial de la distribución geográfica y los limites de las reservas forestales en Bolivia que presentan una figura jurídica proponiendo la protección de las áreas naturales de bosque nativo por su importancia en la producción de oxigeno, absorción de CO2, fijación del hidrógeno a la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/metadata.json"
    title: "Metadatos de geonode:reservasforestales_ed4df4e3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reservas Forestales de Bolivia (2002)"
    alt_label:
      - "geonode:reservasforestales_ed4df4e3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 237389
      sha256: "8078a387ee6861f3894d3c5ec2393250b35cfa7d8de8c39acf181f9c1338fc60"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 474413
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58691
      sha256: "613b63e69075311708be3d951330e9ba0acba1e1f67b357a8773e906d1cd0a42"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.068167, -22.630181, -60.639638, -11.856728]
---

# Reservas Forestales de Bolivia (2002)

Información geoespacial de la distribución geográfica y los limites de las reservas forestales en Bolivia que presentan una figura jurídica proponiendo la protección de las áreas naturales de bosque nativo por su importancia en la producción de oxigeno, absorción de CO2, fijación del hidrógeno a la tierra y por ende producción de agua. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:reservasforestales_ed4df4e3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-69.068167, -22.630181, -60.639638, -11.856728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reservasforestales_ed4df4e3`).
[^metadata]: Metadatos de geonode:reservasforestales_ed4df4e3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reservasforestales_ed4df4e3/datapackage.json`).
