---
type: "Dataset"
title: "Centropogonbrittonianus"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/metadata.json"
    title: "Metadatos de geonode:centropogonbrittonianus_ffaf67dc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centropogonbrittonianus"
    alt_label:
      - "geonode:centropogonbrittonianus_ffaf67dc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4591
      sha256: "d0dd1de140c35448d8fbd6b448da86d22d7c4b16f6560e63955c7ef04714dc08"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46995
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23696
      sha256: "87cf6baa96df377c137b5595cf333e851945a511805ccc97757d7a973cf62f80"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166661, -16.616664, -67.458327, -15.883331]
---

# Centropogonbrittonianus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:centropogonbrittonianus_ffaf67dc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.166661, -16.616664, -67.458327, -15.883331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbrittonianus_ffaf67dc`).
[^metadata]: Metadatos de geonode:centropogonbrittonianus_ffaf67dc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbrittonianus_ffaf67dc/datapackage.json`).
