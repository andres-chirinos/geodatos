---
type: "Dataset"
title: "Cuenca Alta del área Protegida Municipal \"Las Arenas - El Escondido\""
description: "Información geográfica de la Cuenca Alta del Área Protegida Municipal \"Las Arenas - Escondido\", con base legal en la Ordenanza Municipal Nº 007/2010-2011 de 20 de julio de 2010, categorizada como Área Natural de Manejo Integrado (ANMI). Por su ubicación y posición geográfica se encuentran en el mun…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/metadata.json"
    title: "Metadatos de geonode:mmaya_arroyosmicrocuenca_a72007b1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Alta del área Protegida Municipal \"Las Arenas - El Escondido\""
    alt_label:
      - "geonode:mmaya_arroyosmicrocuenca_a72007b1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43837
      sha256: "98eba513bd0b97934122fefc83539ac71eed934e96339ea402ea033cb6017d27"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 139839
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31871
      sha256: "5be067792a63af869fbee851f308c191b3286c51af3c7ca7e1d7146a2057de2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.414673, -10.932079, -65.357445, -10.803918]
---

# Cuenca Alta del área Protegida Municipal "Las Arenas - El Escondido"

Información geográfica de la Cuenca Alta del Área Protegida Municipal "Las Arenas - Escondido", con base legal en la Ordenanza Municipal Nº 007/2010-2011 de 20 de julio de 2010, categorizada como Área Natural de Manejo Integrado (ANMI). Por su ubicación y posición geográfica se encuentran en el municipio de Guayaramerín del departamento de Beni; es una de las microcuencas de vital importancia para el municipio ya que de acuerdo a los antecedentes es un gran centro de agrobiodiversidad y fuente de agua principal para la población.

## Ficha técnica

- **Capa original:** `geonode:mmaya_arroyosmicrocuenca_a72007b1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.414673, -10.932079, -65.357445, -10.803918]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_arroyosmicrocuenca_a72007b1`).
[^metadata]: Metadatos de geonode:mmaya_arroyosmicrocuenca_a72007b1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_arroyosmicrocuenca_a72007b1/datapackage.json`).
