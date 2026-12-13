---
type: "Dataset"
title: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD)_ Bolivia 2018"
description: "El mapa muestra los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico principalmente en el área rural, hasta lograr el acceso universal, a través de programas de extensión de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/metadata.json"
    title: "Metadatos de geonode:municipios_pevd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD)_ Bolivia 2018"
    alt_label:
      - "geonode:municipios_pevd"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3069201
      sha256: "975a55827f8139857a6cfa85f1d83ea7ca9eb71c5364e3bda5d790aa41ddaf0c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6622689
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 370785
      sha256: "d149cbfd94622bc44de644af3d997540d659313f6ec9b611fb4a0b0d6edb94d5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -21.930294, -57.940775, -9.669633]
---

# Municipios del Programa Electricidad para Vivir con Dignidad (PEVD)_ Bolivia 2018

El mapa muestra los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico principalmente en el área rural, hasta lograr el acceso universal, a través de programas de extensión de redes eléctricas en media y baja tensión, densificación de redes, sistemas fotovoltaicos, generadores eólicos, micro centrales hidroeléctricas y pico central hidroeléctricas. El 9 de julio de 2008, el gobierno aprobó el Decreto Supremo N° 29635 para crear el Programa de Electricidad para Vivir con Dignidad (PEVD), dentro del Plan Nacional de Desarrollo, dependiente del Viceministerio de Electricidad y Energías Alternativas con los objetivos de incrementar la cobertura de electricidad en las áreas rural y urbana de Bolivia, mejorar las condiciones de vida, reducir la pobreza, generar empleos y consolidar una estructura productiva, económica y social para todos los bolivianos y cumplir la meta establecida en la Agenda Patriótica 2025. Dato obtenido del PVED a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:municipios_pevd`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-69.644827, -21.930294, -57.940775, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_pevd`).
[^metadata]: Metadatos de geonode:municipios_pevd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_pevd/datapackage.json`).
