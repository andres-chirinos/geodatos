---
type: "Dataset"
title: "Producción de Maíz en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, el área principal se extiende desde municipios que se ubican al este de la zona de los Valles Cerrados, abarcando también (hacia…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/metadata.json"
    title: "Metadatos de geonode:maiz_22b10524 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Maíz en el Departamento de La Paz"
    alt_label:
      - "geonode:maiz_22b10524"
      - "geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1209933
      sha256: "c93af3b53e22f84f4538a1307934a4fef7e0d60191ca702d9eb2fe6759815056"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3249403
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 184870
      sha256: "e51e735ec3f9f1369cba0de3517ffd78e1c9289e1783cfef5ece3739265d4379"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -11.849681]
---

# Producción de Maíz en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, el área principal se extiende desde municipios que se ubican al este de la zona de los Valles Cerrados, abarcando también (hacia el norte) municipios de la zona de los Yungas del Norte (nor-oeste) hasta alcanzar los municipios de la zona de la Amazonia al norte. Otra área importante se ubica al sur- este de la zona de los Yungas del Norte, abarcando también hacia el sur, municipios de la zona de los Valles Cerrados. Son 10 los municipios con mayor producción (61%) donde sobresale el municipio de Inquisivi con el 9%.

## Ficha técnica

- **Capa original:** `geonode:maiz_22b10524`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_22b10524`).
[^metadata]: Metadatos de geonode:maiz_22b10524 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_22b10524/datapackage.json`).
