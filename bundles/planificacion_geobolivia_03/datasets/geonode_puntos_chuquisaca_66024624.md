---
type: "Dataset"
title: "Estado de Proyectos de Extensión y Densificación de redes IDTR II Chuquisaca (Puntos), Bolivia (2018)"
description: "Información geoespacial de los 5890 proyectos de Extensión y Densificación de redes eléctricas en los municipios de Chuquisaca: Sopachuy, San Lucas, El Villar, Presto, Tarabuco, Tarvita, Villa Serrano y Zudañez. La Infraestructura Descentralizada para la Transformación Rural (IDTR II) tiene como ob…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/metadata.json"
    title: "Metadatos de geonode:puntos_chuquisaca_66024624 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estado de Proyectos de Extensión y Densificación de redes IDTR II Chuquisaca (Puntos), Bolivia (2018)"
    alt_label:
      - "geonode:puntos_chuquisaca_66024624"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 233992
      sha256: "4d3adc39154de5d3bc038033e94330cafb6a9d0014a436be511d6b4f3c83b4c2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2634164
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114526
      sha256: "0903dc24c8953686d765ddc0f63dc5fc6a4e21d2271c2a6f512a05fef964fc7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.068146, -20.440906, -64.082506, -18.694378]
---

# Estado de Proyectos de Extensión y Densificación de redes IDTR II Chuquisaca (Puntos), Bolivia (2018)

Información geoespacial de los 5890 proyectos de Extensión y Densificación de redes eléctricas en los municipios de Chuquisaca: Sopachuy, San Lucas, El Villar, Presto, Tarabuco, Tarvita, Villa Serrano y Zudañez. La Infraestructura Descentralizada para la Transformación Rural (IDTR II) tiene como objetivo del proyecto, ampliar el acceso al servicio eléctrico en Zonas no abastecidas del Prestatario, beneficiando a hogares en zonas rurales con niveles elevados de pobreza y falta de cobertura del servicio eléctrico. Información obtenida del Programa Electricidad para Vivir con Dignidad (PEVD) del Ministerio de Energías y actualizado a 16 de junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:puntos_chuquisaca_66024624`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5890
- **Extensión WGS84:** `[-65.068146, -20.440906, -64.082506, -18.694378]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_chuquisaca_66024624`).
[^metadata]: Metadatos de geonode:puntos_chuquisaca_66024624 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_chuquisaca_66024624/datapackage.json`).
