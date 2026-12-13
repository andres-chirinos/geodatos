---
type: "Dataset"
title: "Producción de Manzana en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte, los Valles Cerrados y parte del Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este. Las zonas de producción se van extend…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/metadata.json"
    title: "Metadatos de geonode:manzana_c0c97eae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Manzana en el Departamento de La Paz"
    alt_label:
      - "geonode:manzana_c0c97eae"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 679485
      sha256: "4d8d9751c96babf92f597b066d76bc2dd66b64ea4009a1399cf02dbd948a29f2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1662749
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110868
      sha256: "942a9c5c888678dd498e06bd6588be77dcc800b641f4f0849663e6e0ced89908"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.63193, -66.732113, -11.849681]
---

# Producción de Manzana en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte, los Valles Cerrados y parte del Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este. Las zonas de producción se van extendiendo hacia el nor-oeste de la zona de los Valles Cerrados, hacia el oeste y este de la zona de los Yungas del Norte. Los municipios de Sapahaqui, Luribay y Palca representan a los municipios con mayor producción de Mandarina, con 81% del total. El municipio que sobresale por su producción es Sapahaqui que alcanza el 57% de producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:manzana_c0c97eae`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-69.211963, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzana_c0c97eae`).
[^metadata]: Metadatos de geonode:manzana_c0c97eae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzana_c0c97eae/datapackage.json`).
