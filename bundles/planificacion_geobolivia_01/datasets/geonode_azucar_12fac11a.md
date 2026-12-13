---
type: "Dataset"
title: "Producción de caña de Azucar en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte, este y oeste de la zona de los Yungas del Norte. La otra zona de producción con potencial se ubica en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/metadata.json"
    title: "Metadatos de geonode:azucar_12fac11a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de caña de Azucar en el Departamento de La Paz"
    alt_label:
      - "geonode:azucar_12fac11a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 645957
      sha256: "e48845079703512253248944f56064351c11ec2c2a0bd6e61edfbab2cebd64ad"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1834320
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 116131
      sha256: "422dce0c731a76aff51aaa077437b35b5cc450ef90485dabe9ec3540db2acda6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de caña de Azucar en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte, este y oeste de la zona de los Yungas del Norte. La otra zona de producción con potencial se ubica en los municipios de la zona de la Amazonia. Los municipios de San Buenaventura, Apolo, Caranavi, Ixiamas, Teoponte, Guanay, Palos Blancos y Alto Beni, representan a los municipios con mayor producción de Caña de azúcar, con 98 % del total (tabla). Las ciudades de La Paz y El Alto, son los principales destinos de comercialización, y en menor porcentaje los mercados locales. Sin embargo, el resto de los municipios, también comercializan en los abastos mencionados, aunque en menor porcentaje.

## Ficha técnica

- **Capa original:** `geonode:azucar_12fac11a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_azucar_12fac11a`).
[^metadata]: Metadatos de geonode:azucar_12fac11a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_azucar_12fac11a/datapackage.json`).
