---
type: "Dataset"
title: "Tasa de abandono intra anual por año de escolaridad 2000, (2023)"
description: "El indicador muestra el porcentaje de estudiantes que se matricularon en un año de escolaridad y lo abandonaron antes de que la gestión finalice. Este abandono no debe considerarse permanente ya que, en futuras gestiones, estos estudiantes son susceptibles de reinscribirse al mismo año de escolarid…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/metadata.json"
    title: "Metadatos de geonode:t_abandono_03319d99 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de abandono intra anual por año de escolaridad 2000, (2023)"
    alt_label:
      - "geonode:t_abandono_03319d99"
      - "geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1741715
      sha256: "6f14c89f6c61f775c2c50a74d59cedd15515fcc6242b1ff65467d6a25900ba1e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5076364
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 218085
      sha256: "19c93b26535cdb40c1b8cdb79f2ae31f2d359ec7224da624262b8ea8ef849343"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de abandono intra anual por año de escolaridad 2000, (2023)

El indicador muestra el porcentaje de estudiantes que se matricularon en un año de escolaridad y lo abandonaron antes de que la gestión finalice. Este abandono no debe considerarse permanente ya que, en futuras gestiones, estos estudiantes son susceptibles de reinscribirse al mismo año de escolaridad que abandonaron. Este abandono es diferente del abandono interanual, porque este último mide el porcentaje de estudiantes que se retiran entre una gestión escolar y otra. Dados los niveles de desagregación del indicador, es posible realizar una aproximación a las edades, años de escolaridad y niveles donde se presentan los principales obstáculos en el normal desarrollo de los itinerarios escolares. La disminución en el valor del indicador se traduce en una mejora de las condiciones de progresión y permanencia de los estudiantes.

## Ficha técnica

- **Capa original:** `geonode:t_abandono_03319d99`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_abandono_03319d99`).
[^metadata]: Metadatos de geonode:t_abandono_03319d99 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_abandono_03319d99/datapackage.json`).
