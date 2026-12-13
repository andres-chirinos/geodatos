---
type: "Dataset"
title: "Producción de Plátano Postre en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica entre el norte y este de la zona de los Yungas del Norte. Los municipios de Palos Blancos, Alto Beni, Apolo,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/metadata.json"
    title: "Metadatos de geonode:postre_1fce5cf8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Plátano Postre en el Departamento de La Paz"
    alt_label:
      - "geonode:postre_1fce5cf8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 662040
      sha256: "97b47824583f14d892f03baa323e0c4a015b31d3e6c376220a137b8cdc026cf6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1888437
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119352
      sha256: "3d6afdd001f29bb5b5b8a039e0478abcda578437ee43f54df0852c9a93081756"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Plátano Postre en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica entre el norte y este de la zona de los Yungas del Norte. Los municipios de Palos Blancos, Alto Beni, Apolo, Caranavi, Teoponte, La Asunta y San Buenaventura, representan a los municipios con mayor producción de Postre, con el 91% del total. De manera significativa, la producción de postre en el municipio de Palos Blancos es importante ya que es el 28% de la producción del departamento.

## Ficha técnica

- **Capa original:** `geonode:postre_1fce5cf8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_postre_1fce5cf8`).
[^metadata]: Metadatos de geonode:postre_1fce5cf8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_postre_1fce5cf8/datapackage.json`).
