---
type: "Dataset"
title: "Producción de Lechuga en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados, ligeramente al sur, extendiéndose hacia el sur con municipios de la zona del alti…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/metadata.json"
    title: "Metadatos de geonode:lechuga_13c8a9be en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Lechuga en el Departamento de La Paz"
    alt_label:
      - "geonode:lechuga_13c8a9be"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1156705
      sha256: "14e0af112536307cf7eaa708106b49360b93b258f53c3f85d1aed91d8e7281e3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3318534
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204152
      sha256: "15c0c0ca0030f6355ac1b6b33b0d9042148688cbcad6609cb9aa1a259f49046f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Lechuga en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados, ligeramente al sur, extendiéndose hacia el sur con municipios de la zona del altiplano Norte (sur-este) y un municipio del Altiplano Central ubicada al sur-este. Santiago de Callapa es el municipio con la mayor producción con el 30% del total.

## Ficha técnica

- **Capa original:** `geonode:lechuga_13c8a9be`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lechuga_13c8a9be`).
[^metadata]: Metadatos de geonode:lechuga_13c8a9be en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lechuga_13c8a9be/datapackage.json`).
