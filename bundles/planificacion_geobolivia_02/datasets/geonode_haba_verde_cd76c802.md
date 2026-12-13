---
type: "Dataset"
title: "Producción de Haba Verde en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de Yungas del Norte, Valles Cerrados, Altiplano Norte y la zona del Altiplano Central del Departamento. El área principal con una producción potencial se ubica en la mayoría de los municipios de la zona del Altiplano Norte, exten…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/metadata.json"
    title: "Metadatos de geonode:haba_verde_cd76c802 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Haba Verde en el Departamento de La Paz"
    alt_label:
      - "geonode:haba_verde_cd76c802"
      - "geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1042712
      sha256: "d72dc7b91042faeab51f9a54be0eaebce5ef61cfe96d0106f24beea9d591987c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2673498
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 229986
      sha256: "f4cbba2ec8d1488c67ed7a7f4ff37f52beb2bdc72fb22f1951b114111960727d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -13.950867]
---

# Producción de Haba Verde en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de Yungas del Norte, Valles Cerrados, Altiplano Norte y la zona del Altiplano Central del Departamento. El área principal con una producción potencial se ubica en la mayoría de los municipios de la zona del Altiplano Norte, extendiéndose hacia sur y sur-este con municipios de los Valles Cerrados y del Altiplano Central. El principal productor de haba verde es el municipio de Achacachi con el 19%. La producción de este cultivo se distribuye en 70 de los 87 municipios del departamento, siendo 20 municipios los más representativos llegando al 78% de la producción total.

## Ficha técnica

- **Capa original:** `geonode:haba_verde_cd76c802`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_haba_verde_cd76c802`).
[^metadata]: Metadatos de geonode:haba_verde_cd76c802 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_haba_verde_cd76c802/datapackage.json`).
