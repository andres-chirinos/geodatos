---
type: "Dataset"
title: "Grandes Zonas Productivas de Bolivia"
description: "Para la descripción individual de las mismas, se consideró características técnicas, sociales, económicas, clima, fisiografía, geología, altitud entre otros, por diferentes autores especializados en el tema. Asimismo se consideró sus características fisiográficas para determinar previa identificaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/metadata.json"
    title: "Metadatos de geonode:zonas_agroproductivas_a1e7fbc5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grandes Zonas Productivas de Bolivia"
    alt_label:
      - "geonode:zonas_agroproductivas_a1e7fbc5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 560121
      sha256: "141ba52845e925375d8df3d6f9b65677b536468d3e44a9fbd9e81bea963d3cbf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234786
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144582
      sha256: "25008eb28371ff51ddb68bba01ac86d9a9f3add3b493af6947803359697482b1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644495, -22.905969, -57.454167, -9.669053]
---

# Grandes Zonas Productivas de Bolivia

Para la descripción individual de las mismas, se consideró características técnicas, sociales, económicas, clima, fisiografía, geología, altitud entre otros, por diferentes autores especializados en el tema. Asimismo se consideró sus características fisiográficas para determinar previa identificación de capacidades y potencialidades agropecuarias, para coadyuvar en el proceso de gestión de riesgo agropecuario y principalmente en la planificación del desarrollo, dado los cambios climáticos en los sistemas de producción comprendidos en cada gran región.

## Ficha técnica

- **Capa original:** `geonode:zonas_agroproductivas_a1e7fbc5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.644495, -22.905969, -57.454167, -9.669053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_agroproductivas_a1e7fbc5`).
[^metadata]: Metadatos de geonode:zonas_agroproductivas_a1e7fbc5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_agroproductivas_a1e7fbc5/datapackage.json`).
