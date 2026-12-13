---
type: "Dataset"
title: "Localización de Silos EMAPA (2017)"
description: "Información geoespacial de los silos de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado a marzo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/metadata.json"
    title: "Metadatos de geonode:silos_emapa2017_a3cc31c1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Silos EMAPA (2017)"
    alt_label:
      - "geonode:silos_emapa2017_a3cc31c1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3561
      sha256: "83f16a85eb9339ea676b94e03ec5a38bebae5d9173907d4e00296f8add240f3b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2943
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19590
      sha256: "66006376760a953bc5f3593701c3f222e0764bffb64abf5dd74651158eac3808"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.457581, -21.265747, -62.561504, -16.849116]
---

# Localización de Silos EMAPA (2017)

Información geoespacial de los silos de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:silos_emapa2017_a3cc31c1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.457581, -21.265747, -62.561504, -16.849116]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_silos_emapa2017_a3cc31c1`).
[^metadata]: Metadatos de geonode:silos_emapa2017_a3cc31c1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_silos_emapa2017_a3cc31c1/datapackage.json`).
