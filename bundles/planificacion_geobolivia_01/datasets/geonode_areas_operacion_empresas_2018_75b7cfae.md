---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia (2018)"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Con…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/metadata.json"
    title: "Metadatos de geonode:areas_operacion_empresas_2018_75b7cfae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia (2018)"
    alt_label:
      - "geonode:areas_operacion_empresas_2018_75b7cfae"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3179583
      sha256: "f9bd4df470f53db612321a03a9334d4e061773cbc0aa7a14f62145a05db684e8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6996657
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 935179
      sha256: "73fc102831bdfcb7aa8c491351d3e993356aa71f67271553d0c54575775ad753"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870911, -57.703625, -10.501822]
---

# Áreas de operación del sistema eléctrico en Bolivia (2018)

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE) con datos actualizados a marzo del año 2018.

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_empresas_2018_75b7cfae`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 240
- **Extensión WGS84:** `[-69.537162, -22.870911, -57.703625, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_operacion_empresas_2018_75b7cfae`).
[^metadata]: Metadatos de geonode:areas_operacion_empresas_2018_75b7cfae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_operacion_empresas_2018_75b7cfae/datapackage.json`).
