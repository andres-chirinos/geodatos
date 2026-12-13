---
type: "Dataset"
title: "Producción de Frutilla en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y el Altiplano del Departamento. Se identifica una zona de producción que abarca desde el este, Nor-este de la zona de los Yungas del Norte, hasta el este de la zona del Altiplano Norte. Los municipios de Irupa…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/metadata.json"
    title: "Metadatos de geonode:frutilla_64775f54 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Frutilla en el Departamento de La Paz"
    alt_label:
      - "geonode:frutilla_64775f54"
      - "geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 269720
      sha256: "3a0ab6ca7191a6ca37e5cd040545520d4524dee773e2742da34df88d02fcd948"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 748095
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99096
      sha256: "d0f6ac1b2f0b2a5c871c7fcb12b6483e75657de21e4d5af7d5f1e062bd755bbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728403, -17.312575, -66.732113, -15.560989]
---

# Producción de Frutilla en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y el Altiplano del Departamento. Se identifica una zona de producción que abarca desde el este, Nor-este de la zona de los Yungas del Norte, hasta el este de la zona del Altiplano Norte. Los municipios de Irupana, Coripata y Yanacachi representan a los municipios con mayor producción de Frutilla, con más del 92, % del total. Sobresale con una producción significativa el municipio de Irupana, su producción es el 55% del total departamental.

## Ficha técnica

- **Capa original:** `geonode:frutilla_64775f54`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.728403, -17.312575, -66.732113, -15.560989]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frutilla_64775f54`).
[^metadata]: Metadatos de geonode:frutilla_64775f54 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frutilla_64775f54/datapackage.json`).
