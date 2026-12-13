---
type: "Dataset"
title: "Incendios forestales en Bolivia (2002)"
description: "Información geoespacial de la distribución de las zonas afectadas por los incendios forestales y hace referencia a los reportes de quemas (chaqueos ) y que se constituyen en un riesgo por la amenaza de incendio para los bosques circundantes y la población rural dispersa o concentrada. Se localiza p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/metadata.json"
    title: "Metadatos de geonode:incendiosforestales_1b49c948 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Incendios forestales en Bolivia (2002)"
    alt_label:
      - "geonode:incendiosforestales_1b49c948"
      - "geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89606
      sha256: "f6ee008baa78a61b59661583fab106e7be2df239e75b80ff6477de51d8a49294"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 438398
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51962
      sha256: "108b9dbf3ca6f1bcfe06f376439c967deb8f89c6621b33d75556fb2ab879af6b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.574866, -21.045974, -57.625026, -12.082682]
---

# Incendios forestales en Bolivia (2002)

Información geoespacial de la distribución de las zonas afectadas por los incendios forestales y hace referencia a los reportes de quemas (chaqueos ) y que se constituyen en un riesgo por la amenaza de incendio para los bosques circundantes y la población rural dispersa o concentrada. Se localiza principalmente en el departamento de Santa Cruz, donde la actividad y presencia antrópica es baja a moderada. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:incendiosforestales_1b49c948`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1823
- **Extensión WGS84:** `[-68.574866, -21.045974, -57.625026, -12.082682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_incendiosforestales_1b49c948`).
[^metadata]: Metadatos de geonode:incendiosforestales_1b49c948 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_incendiosforestales_1b49c948/datapackage.json`).
