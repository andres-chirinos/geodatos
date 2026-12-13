---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Carbono Organico"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante del carbono organico, en el marco del Plan Director de la Cuenca del Río Yapacaní."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/metadata.json"
    title: "Metadatos de geonode:carbono_organico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Carbono Organico"
    alt_label:
      - "geonode:carbono_organico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 726255
      sha256: "bd34760c1fc2bb327a3466a953d6cdad4e3020365891ef450b5fd4df84c74355"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1700179
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 149193
      sha256: "1c36ca57ff20ad8be875e3e99a335eeb0d06b19563acfb39f37d1ca3896c9f38"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Carbono Organico

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante del carbono organico, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:carbono_organico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_carbono_organico`).
[^metadata]: Metadatos de geonode:carbono_organico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_carbono_organico/datapackage.json`).
