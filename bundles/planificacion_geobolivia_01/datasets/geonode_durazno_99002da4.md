---
type: "Dataset"
title: "Producción de Durazno en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. Se identifican dos zonas de mayor producción de esta fruta, por un lado, la zona de mayor producción se ubica al sur- este de la zona de los Yungas del Norte y sur-este…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/metadata.json"
    title: "Metadatos de geonode:durazno_99002da4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Durazno en el Departamento de La Paz"
    alt_label:
      - "geonode:durazno_99002da4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 583293
      sha256: "a0f52cfda611bb5a8bfa8648ce63af935b6338e8574e68a2b25cd13af135f1b1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1548774
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140759
      sha256: "f8d420326d8827f404fa911ad3bce2d17191480d627e2d41f147abf410e44f95"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -14.497991]
---

# Producción de Durazno en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. Se identifican dos zonas de mayor producción de esta fruta, por un lado, la zona de mayor producción se ubica al sur- este de la zona de los Yungas del Norte y sur-este de la zona de los Valles Cerrados. Por otro lado, zonas potenciales de producción se ubican al oeste de la zona de los Valles Cerrados. Los municipios de Luribay, Sapahaqui, Inquisivi, Palca, Sorata y Cairoma, representan a los municipios con mayor producción de durazno, con 94 % del total. Sobresale con la mayor producción el municipio de Luribay, que produce el 40%.

## Ficha técnica

- **Capa original:** `geonode:durazno_99002da4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_durazno_99002da4`).
[^metadata]: Metadatos de geonode:durazno_99002da4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_durazno_99002da4/datapackage.json`).
