---
type: "Dataset"
title: "Producción de Pasto Llorón en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central. La zona potencial de producción de este cultivo se extiende desde los municipios del Altiplano Norte (zonas potenciales de producción) hasta los…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/metadata.json"
    title: "Metadatos de geonode:pasto_52a1c2c8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Pasto Llorón en el Departamento de La Paz"
    alt_label:
      - "geonode:pasto_52a1c2c8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 488812
      sha256: "222de5e6390c7b110bf32e0fd79c653619d84fd30cf0bf9557bd3754bcfedd41"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1250109
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124296
      sha256: "da7c67d5161608cef97bbdb397db3fcdd6ee160b2e1ba3082d9594298e06e703"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -14.497991]
---

# Producción de Pasto Llorón en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central. La zona potencial de producción de este cultivo se extiende desde los municipios del Altiplano Norte (zonas potenciales de producción) hasta los municipios ubicados hacia el sur de la zona del Altiplano Norte, próximos al lago Titicaca. Los municipios de Corocoro, San Pedro de Curahuara, Patacamaya, Waldo Ballivián, Papel Pampa y Umala son los municipios con mayor superficie de Pasto llorón, su porcentaje de producción de estos municipios llega al 79% del total.

## Ficha técnica

- **Capa original:** `geonode:pasto_52a1c2c8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pasto_52a1c2c8`).
[^metadata]: Metadatos de geonode:pasto_52a1c2c8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pasto_52a1c2c8/datapackage.json`).
