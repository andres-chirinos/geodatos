---
type: "Dataset"
title: "Localización de Centros de Acogida SEDEGES, Departamento de La Paz (2018)"
description: "Información geoespacial de la ubicación de los centros de acogida que están a cargo de la Servicio Departamental de Gestión Social (SEDEGES) del Gobierno Autónomo Departamental de La Paz. El objetivo del SEDEGES es coadyuvar en la restitución de sus derechos de niñas, niños, adolescentes, jóvenes,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/metadata.json"
    title: "Metadatos de geonode:centro_acogida_lpz2018_860e0ce4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Centros de Acogida SEDEGES, Departamento de La Paz (2018)"
    alt_label:
      - "geonode:centro_acogida_lpz2018_860e0ce4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4884
      sha256: "e6f330c9d948825ee9d3f20a3f5c7a2c318f4d4ca4c96dc6cb660143440f67eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5879
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17996
      sha256: "a1aca4c40f18f71e2dccf52dfe314a64f5aeacd38fc7b691b34c3661e804e8d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.29197, -16.5304, -67.73962, -16.39748]
---

# Localización de Centros de Acogida SEDEGES, Departamento de La Paz (2018)

Información geoespacial de la ubicación de los centros de acogida que están a cargo de la Servicio Departamental de Gestión Social (SEDEGES) del Gobierno Autónomo Departamental de La Paz. El objetivo del SEDEGES es coadyuvar en la restitución de sus derechos de niñas, niños, adolescentes, jóvenes, mujeres, adultos, personas adultas mayores y personas con discapacidad, brindando atención integral a través de la intervención de los equipos multidisciplinarios en Centros de Acogida, Institutos, Programas, Proyectos y otros servicios. Información obtenida del SEDEGES a junio 2018.

## Ficha técnica

- **Capa original:** `geonode:centro_acogida_lpz2018_860e0ce4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.29197, -16.5304, -67.73962, -16.39748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centro_acogida_lpz2018_860e0ce4`).
[^metadata]: Metadatos de geonode:centro_acogida_lpz2018_860e0ce4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centro_acogida_lpz2018_860e0ce4/datapackage.json`).
