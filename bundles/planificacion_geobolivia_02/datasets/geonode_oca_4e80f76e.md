---
type: "Dataset"
title: "Producción de Oca en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyr en 3 áreas, en el área principal se ubica en el Al…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/metadata.json"
    title: "Metadatos de geonode:oca_4e80f76e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Oca en el Departamento de La Paz"
    alt_label:
      - "geonode:oca_4e80f76e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1044433
      sha256: "b962a398a4c3e22ee0b2c1dfab5d9570b201bb3737464ba99679810ea3f72f4e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2589565
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 220418
      sha256: "88f62d6eb11087049303de78a2560289cab2400626bc7a0837b9dbbe54b844d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -13.950867]
---

# Producción de Oca en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyr en 3 áreas, en el área principal se ubica en el Altiplano norte, una segunda área se ubica hacia el noroestede la zona de los Valles Cerrados y la tercera ubicada al sur-este de las conas de los Valles Cerrados y el Altiplano Centrel. Una mayoría de los municipios (65 de los 87 municipios) produce este cultivo, siendo el principal productor el municipio de Achacachi con el 11% a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:oca_4e80f76e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oca_4e80f76e`).
[^metadata]: Metadatos de geonode:oca_4e80f76e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oca_4e80f76e/datapackage.json`).
