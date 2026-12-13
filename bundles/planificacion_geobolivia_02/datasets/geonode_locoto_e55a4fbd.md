---
type: "Dataset"
title: "Producción de Locoto en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados y Altiplano Norte del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Yungas del Norte, hacia el sur-este, colindando con munici…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/metadata.json"
    title: "Metadatos de geonode:locoto_e55a4fbd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Locoto en el Departamento de La Paz"
    alt_label:
      - "geonode:locoto_e55a4fbd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 609192
      sha256: "b3def545530f29012eb30eaeba27a80015d44f1347df5bc81217e77eef7b10c0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1655193
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144489
      sha256: "58a806cf75b6d9d2d5efaa336b98221a3916f98eac516580c303be605de1d3ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250214, -17.312575, -66.732113, -13.950867]
---

# Producción de Locoto en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados y Altiplano Norte del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Yungas del Norte, hacia el sur-este, colindando con municipios productores de la zona de los Valles Cerrados (sur-este). Los municipios de Ayata, Palca, Inquisivi y Cairoma son los mas representativos en la producción de locoto, hacen el 78% de la producción total. La producción del municipio de Ayata es importante debido a que alcanza al 36% de producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:locoto_e55a4fbd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-69.250214, -17.312575, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_locoto_e55a4fbd`).
[^metadata]: Metadatos de geonode:locoto_e55a4fbd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_locoto_e55a4fbd/datapackage.json`).
