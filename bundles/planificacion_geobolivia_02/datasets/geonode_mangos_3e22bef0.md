---
type: "Dataset"
title: "Producción de Mangos en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en la zona de los Yungas del Norte, entre el centro, este y sur-este. Los municipios de Caju…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/metadata.json"
    title: "Metadatos de geonode:mangos_3e22bef0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Mangos en el Departamento de La Paz"
    alt_label:
      - "geonode:mangos_3e22bef0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 676819
      sha256: "45bb6f9445b3f6f0a4432e09e26a3b54835f7c5b239c700c087fc0145adfcae2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1934672
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123871
      sha256: "13eeb109fff5a8b2e85fe317e5f305a2536c70b430d3cebb71e3c93749614b96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Mangos en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en la zona de los Yungas del Norte, entre el centro, este y sur-este. Los municipios de Cajuata, Irupana y Caranavi son los municipios con mayor producción de mangos, teniendo el 84% de la producción total en el departamento. Es importante la producción del municipio de Cajuata que llega al 44% de la producción, siendo el más representativo en el departamento.

## Ficha técnica

- **Capa original:** `geonode:mangos_3e22bef0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mangos_3e22bef0`).
[^metadata]: Metadatos de geonode:mangos_3e22bef0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mangos_3e22bef0/datapackage.json`).
