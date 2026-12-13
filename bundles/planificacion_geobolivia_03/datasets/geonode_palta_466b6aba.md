---
type: "Dataset"
title: "Producción de Palta en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida entre el centro, este y sur-este de la zona de los Yungas del Norte. Los municipios de Caranav…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/metadata.json"
    title: "Metadatos de geonode:palta_466b6aba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Palta en el Departamento de La Paz"
    alt_label:
      - "geonode:palta_466b6aba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 705296
      sha256: "e402740ad5c64467ccb18f83592eb7138e4b4bbeb9cc4452a3ab20a68f51854e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2018051
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129669
      sha256: "7c180e2a08fc73d267bbe033d0bc451ab567027f9f44291a0050218142de6446"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Palta en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida entre el centro, este y sur-este de la zona de los Yungas del Norte. Los municipios de Caranavi, Cajuata, Coroico, Sorata y La Asunta, representan a los municipios con mayor producción de Palta, con el 85% del total. Es muy importante y sobresaliente la producción de palta en el municipio de Caranavi, que de manera individual es el 66% de la producción del departamento.

## Ficha técnica

- **Capa original:** `geonode:palta_466b6aba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_palta_466b6aba`).
[^metadata]: Metadatos de geonode:palta_466b6aba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_palta_466b6aba/datapackage.json`).
